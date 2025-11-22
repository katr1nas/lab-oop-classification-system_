from utils.reader import load_aliens

def main():
    aliens = load_aliens("input.json")

    print("Let's go")
    for a in aliens[:10]:
        print(a)

if __name__ == "__main__":
    main()
