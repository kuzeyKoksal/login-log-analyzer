def fileReader(filename):
    userInfo = {}
    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            date, id, ip, outcome = line.split(";")

            if id not in userInfo:
                userInfo[id] = {
                    'totValid': 0,
                    'totFail': 0,
                    'ips': set(),
                    'currentFailStreak': 0,
                    'maxFailStreak': 0
                }

            userInfo[id]['ips'].add(ip)

            if outcome == "OK":
                userInfo[id]['totValid'] += 1
                userInfo[id]['maxFailStreak'] = max(
                    userInfo[id]['maxFailStreak'],
                    userInfo[id]['currentFailStreak']
                )
                userInfo[id]['currentFailStreak'] = 0

            elif outcome == "FAIL":
                userInfo[id]['totFail'] += 1
                userInfo[id]['currentFailStreak'] += 1

            else:
                raise ValueError("invalid outcome!")

    for info in userInfo.values():
        info['maxFailStreak'] = max(info['maxFailStreak'], info['currentFailStreak'])

    return userInfo


def writeSummary(userInfo, filename):
    with open(filename, "w") as file:

        file.write("Users\n")

        for user, info in userInfo.items():
            file.write(
                f"{user}  OK={info['totValid']}  FAIL={info['totFail']}  "
                f"IPs={len(info['ips'])}  MAX_FAIL_CONSEC={info['maxFailStreak']}\n"
            )

        file.write("\nSuspicious users\n")

        for user, info in userInfo.items():
            if info['maxFailStreak'] >= 3:
                file.write(f"{user}\n")


def main():
    userInfo = fileReader("logs.txt")
    writeSummary(userInfo, "reportNew.txt")


main()
