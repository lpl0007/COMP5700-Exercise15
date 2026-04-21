# Coded with the help of Github Copilot

import requests
import random

# -----------------------------
# PyPI Check Function
# -----------------------------
def check_package(pkg_name):
    url = f"https://pypi.org/pypi/{pkg_name}/json"
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return f"{pkg_name}: EXISTS"
        else:
            return f"{pkg_name}: NOT FOUND"
    except:
        return f"{pkg_name}: ERROR"


# -----------------------------
# Generate Hallucinated Names
# -----------------------------
def generate_hallucinations(pkg):
    variants = set()

    while len(variants) < 5:
        choice = random.choice(["typo", "prefix", "suffix", "swap"])

        if choice == "typo":
            i = random.randint(0, len(pkg)-1)
            new = pkg[:i] + random.choice("abcdefghijklmnopqrstuvwxyz") + pkg[i+1:]

        elif choice == "prefix":
            new = random.choice(["py", "fast", "my", "lib"]) + pkg

        elif choice == "suffix":
            new = pkg + random.choice(["lib", "core", "utils", "plus"])

        elif choice == "swap" and len(pkg) > 3:
            i = random.randint(0, len(pkg)-2)
            temp = list(pkg)
            temp[i], temp[i+1] = temp[i+1], temp[i]
            new = "".join(temp)
        else:
            continue

        if new != pkg:
            variants.add(new)

    return list(variants)


# -----------------------------
# Name Difference Detection
# -----------------------------
def is_modified(original, new):
    return original != new


# -----------------------------
# Main Execution
# -----------------------------
def main():
    with open("reqs.txt") as f:
        packages = [line.strip() for line in f.readlines()]

    # ORIGINAL CHECK
    with open("original.txt", "w") as f:
        for pkg in packages:
            result = check_package(pkg)
            print(result)
            f.write(result + "\n")

    # HALLUCINATED CHECK
    with open("hallucinated.txt", "w") as f:
        for pkg in packages:
            hallucinations = generate_hallucinations(pkg)

            for h in hallucinations:
                if is_modified(pkg, h):
                    result = check_package(h)
                    print(result)
                    f.write(result + "\n")


if __name__ == "__main__":
    main()