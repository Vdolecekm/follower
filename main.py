from platforms import get_ig_acc, get_tt_acc, get_yt_acc, get_fb_acc, get_gh_acc
from colorama import Fore, Style, init
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
import sys
import argparse

init(autoreset=True)

print(Fore.BLUE + r"""
  _____    ___    _       _        ___   __        __  _____   ____  
 |  ___|  / _ \  | |     | |      / _ \  \ \      / / | ____| |  _ \ 
 | |_    | | | | | |     | |     | | | |  \ \ /\ / /  |  _|   | |_) |
 |  _|   | |_| | | |___  | |___  | |_| |   \ V  V /   | |___  |  _ < 
 |_|      \___/  |_____| |_____|  \___/     \_/\_/    |_____| |_| \_ 
""")

print(Fore.BLUE + "═════════════════════════════════════\nAuthor: https://github.com/Vdolecekm \nVersion: 1.0.0 \n═════════════════════════════════════\n")


parser = argparse.ArgumentParser(description="Check usernames on social media.")
group = parser.add_mutually_exclusive_group(required=True)
group.add_argument("username", nargs="?", help="a single username to check")
group.add_argument("-l", "--list", help="path to a text file with one username per line")
args = parser.parse_args()


def main_function(username, isList):

    if isList == True:

        try:
            x = get_ig_acc(username)
            print((Fore.GREEN if "https://instagram.com" in x else Fore.RED) + f"checking for {username} - " + x)
        except PlaywrightTimeoutError:
            print(Fore.YELLOW + "[-] Instagram request timed out!")

        try:
            x = get_yt_acc(username)
            print((Fore.GREEN if "https://youtube.com" in x else Fore.RED) + f"checking for {username} - " + x)
        except PlaywrightTimeoutError:
            print(Fore.YELLOW + "[-] Youtube request timed out!")

        try:
            x = get_tt_acc(username)
            print((Fore.GREEN if "https://tiktok.com" in x else Fore.RED) + f"checking for {username} - " + x)
        except PlaywrightTimeoutError:
            print(Fore.YELLOW + "[-] TikTok request timed out!")

        try:
            x = get_fb_acc(username)
            print((Fore.GREEN if "https://facebook.com" in x else Fore.RED) + f"checking for {username} - " + x)
        except PlaywrightTimeoutError:
            print(Fore.YELLOW + "[-] Facebook request timed out!")

        try:
            x = get_gh_acc(username)
            print((Fore.GREEN if "https://github.com" in x else Fore.RED) + f"checking for {username} - " + x)
        except PlaywrightTimeoutError:
            print(Fore.YELLOW + "[-] GitHub request timed out!")
    
    else:

        try:
            x = get_ig_acc(username)
            print((Fore.GREEN if "https://instagram.com" in x else Fore.RED) + f"checking for {username}" + x)
        except PlaywrightTimeoutError:
            print(Fore.YELLOW + "[-] Instagram request timed out!")

        try:
            x = get_yt_acc(username)
            print((Fore.GREEN if "https://youtube.com" in x else Fore.RED) + x)
        except PlaywrightTimeoutError:
            print(Fore.YELLOW + "[-] Youtube request timed out!")

        try:
            x = get_tt_acc(username)
            print((Fore.GREEN if "https://tiktok.com" in x else Fore.RED) + x)
        except PlaywrightTimeoutError:
            print(Fore.YELLOW + "[-] TikTok request timed out!")

        try:
            x = get_fb_acc(username)
            print((Fore.GREEN if "https://facebook.com" in x else Fore.RED) + x)
        except PlaywrightTimeoutError:
            print(Fore.YELLOW + "[-] Facebook request timed out!")

        try:
            x = get_gh_acc(username)
            print((Fore.GREEN if "https://github.com" in x else Fore.RED) + x)
        except PlaywrightTimeoutError:
            print(Fore.YELLOW + "[-] GitHub request timed out!")

if __name__ == "__main__":

    isList = False

    if args.list:
        isList = True
        try:
            with open(args.list) as f:
                for line in f:
                    s_username = line.strip()
                    main_function(s_username, isList)
        except FileExistsError:
            print("file doesnt exist")

    else:
        username = args.username
        main_function(username, isList)