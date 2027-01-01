import glob
import sys
from datetime import datetime
import os


games = []

#r"C:\Program Files (x86)\Steam\steamapps\appmanifest_3527290.acf"
def get_value(path, key):
    f = open(path)
    for line in f:
        if '"'+key+'"' in line:
            text = line.split('"')
            return text[3]

def get_play(game):
    return game["lastPlayed"]

def get_size(game):
    return game["size"]

def get_name(game):
    return game["name"]

def format_size(size):
    if size>=1_000_000_000:
        return f"{size/1000000000:.2f} GB"
    else:
        return f"{size/1000000:.2f} MB"




for path in glob.glob(r"C:\Program Files (x86)\Steam\steamapps\appmanifest_*.acf"):
    name = get_value(path, "name")
    appid = get_value(path, "appid")
    lastPlayed = int(get_value(path, "LastPlayed"))
    size = int(get_value(path, "SizeOnDisk"))

    if name != "Steamworks Common Redistributables":
        game = {"name": name, "appid": appid, "lastPlayed": lastPlayed, "size": size}
        games.append(game)

choice = "lastPlayed"
if len(sys.argv) > 1:
    choice = sys.argv[1]

if choice == "size":
    games.sort(key=get_size, reverse=True)
elif choice == "name":
    games.sort(key=get_name)
else:
    games.sort(key=get_play)

longest = 0
for game in games:
    if len(game['name']) > longest:
        longest = len(game['name'])

total = 0

counter_notime = 0
total_notime = 0

print(r"""
  ______   _________  ________    ____       ______  __        ______   _________   ____      _________   ______
 /  ____> /\__    __\/\  ____/   /   _\__   /\   __\/  \_     /  ____> /\__    __\ /   _\__  /\__    __\ /  ____>
/\_____ \_\/__/\ ,\_/\ \,\__/_  /\  \/> ,\  \ \  \/\ <\ ,\   /\_____ \_\/__/\ ,\_//\  \/> ,\ \/__/\ ,\_//\_____ \_
\/____/> ,\   \ \ \\  \ \\ __/_ \ \   __ \\  \ \  \ \/ \ \\  \/____/> ,\   \ \ \\ \ \   __ \\    \ \ \\ \/____/> ,\
  /\______/    \ \__\  \ \_____\ \ \__\/\__\  \ \__\/ \ \__\   /\______/    \ \__\ \ \__\/\__\    \ \__\  /\______/
  \/_____/      \/__/   \/_____/  \/__/\/__/   \/__/   \/__/   \/_____/      \/__/  \/__/\/__/     \/__/  \/_____/
""")
print("by Emre Catalagac\n")

for game in games:
    print(game['name'].ljust(longest), end=" | ")
    if game['lastPlayed'] != 0:
        print(datetime.fromtimestamp(game['lastPlayed']).strftime("%d %B %Y").ljust(17), end=" | ")
    else:
        print("No data".ljust(17), end=" | ")
        total_notime = total_notime + game['size']
        counter_notime = counter_notime + 1
    print(format_size(game['size']).rjust(10))
    total = total + game['size']

print(f"{len(games)} games installed, {format_size(total)} total")

if counter_notime>0:
    print(f"{counter_notime} games not played since install, {format_size(total_notime)} total")
    for game in games:
        if game['lastPlayed'] == 0:
            print(f"- {game['name']}")
    answer = input("Uninstall unused games? y/n ")
    if answer.lower() == "y":
        for game in games:
            if game['lastPlayed'] == 0:
                os.startfile(f"steam://uninstall/{game['appid']}")
                print(f"Asked Steam to uninstall {game['name']}")

