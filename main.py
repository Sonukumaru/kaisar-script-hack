import aiohttp
import asyncio
import brotli
import gzip
import re
from colorama import init as colorama_init, Fore, Style

colorama_init(autoreset=True)

BALANCE_URL = "https://zero-api.kaisar.io/user/balances?symbol=point"
SPIN_URL = "https://zero-api.kaisar.io/lucky/spin"
CONVERT_URL = "https://zero-api.kaisar.io/lucky/convert"

timeout = aiohttp.ClientTimeout(total=10)

ACCOUNT_COLORS = [
    Fore.RED, Fore.GREEN, Fore.YELLOW, Fore.BLUE,
    Fore.MAGENTA, Fore.CYAN, Fore.LIGHTRED_EX, Fore.LIGHTGREEN_EX,
    Fore.LIGHTYELLOW_EX, Fore.LIGHTBLUE_EX, Fore.LIGHTMAGENTA_EX, Fore.LIGHTCYAN_EX
]

def get_headers(token):
    return {
        "accept": "*/*",
        "accept-encoding": "gzip, deflate, br",
        "authorization": f"Bearer {token.strip()}",
        "content-type": "application/json",
        "origin": "https://zero.kaisar.io",
        "referer": "https://zero.kaisar.io/",
        "user-agent": "Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Mobile Safari/537.36",
    }

async def decode_response(resp):
    raw_data = await resp.read()
    encoding = resp.headers.get("content-encoding", "")
    try:
        if "br" in encoding:
            raw_data = brotli.decompress(raw_data)
        elif "gzip" in encoding:
            raw_data = gzip.decompress(raw_data)
    except:
        pass
    return raw_data.decode("utf-8", errors="ignore")

async def is_token_valid(session, headers):
    try:
        async with session.get(BALANCE_URL, headers=headers) as resp:
            return resp.status == 200
    except:
        return False

async def check_balance(session, headers, name, color):
    try:
        async with session.get(BALANCE_URL, headers=headers) as resp:
            decoded = await decode_response(resp)
            match = re.search(r'"balance":"?([\d.]+)"?', decoded)
            if match:
                balance = float(match.group(1))
                print(f"{color}[{name}] {Style.BRIGHT}💰 Current balance: {Fore.YELLOW}{balance}{Style.RESET_ALL} points")
                return balance
            return None
    except:
        return None

async def buy_ticket(session, headers, count, name, color):
    try:
        for _ in range(count):
            await session.post(CONVERT_URL, headers=headers, json={})
        print(f"{color}[{name}] 🎟 Ticket purchase complete — {Fore.MAGENTA}{count}{Style.RESET_ALL} ticket(s) added!")
    except Exception as e:
        print(f"{color}[{name}] {Fore.RED}Ticket buying error: {e}{Style.RESET_ALL}")

async def spin(session, headers):
    try:
        async with session.post(SPIN_URL, headers=headers, json={}) as resp:
            return resp.status
    except:
        return None

async def worker(token, target, name, color):
    headers = get_headers(token)
    async with aiohttp.ClientSession(timeout=timeout) as session:
        if not await is_token_valid(session, headers):
            print(f"{color}[{name}] {Fore.RED}Invalid token — skipping this account.{Style.RESET_ALL}")
            return

        while True:
            balance = await check_balance(session, headers, name, color)
            if balance is None:
                print(f"{color}[{name}] {Fore.RED}Failed to fetch balance — retrying in 5s...{Style.RESET_ALL}")
                await asyncio.sleep(5)
                continue

            if balance >= target:
                print(f"{color}[{name}] {Fore.GREEN}{Style.BRIGHT}🎉 Target achieved! Stopping now.{Style.RESET_ALL}")
                break

            if balance >= 300:
                tickets = int(balance // 300)
                await buy_ticket(session, headers, min(tickets, 1), name, color)
            else:
                print(f"{color}[{name}] {Fore.YELLOW}⚠ Insufficient points — waiting 50s...{Style.RESET_ALL}")
                await asyncio.sleep(50)
                continue

            results = await asyncio.gather(*[spin(session, headers) for _ in range(500)])
            spins = sum(1 for r in results if r == 200)
            print(f"{color}[{name}] 🎰 Lucky wheel finished — 🎯 {Fore.GREEN}{spins}{Style.RESET_ALL} spins hit!")
            await asyncio.sleep(1)

async def main():
    print(f"{Fore.CYAN}{Style.BRIGHT}Enter your account tokens below (press Enter twice when done):{Style.RESET_ALL}")
    tokens = []
    while True:
        token = input()
        if not token.strip():
            break
        tokens.append(token.strip())

    if not tokens:
        print(f"{Fore.RED}No tokens provided. Exiting...{Style.RESET_ALL}")
        return

    target = float(input(f"{Fore.LIGHTCYAN_EX}Enter target points: {Style.RESET_ALL}"))
    tasks = []
    for i, token in enumerate(tokens):
        color = ACCOUNT_COLORS[i % len(ACCOUNT_COLORS)]
        tasks.append(worker(token, target, f"Your Account #{i+1}", color))

    await asyncio.gather(*tasks)

asyncio.run(main())
