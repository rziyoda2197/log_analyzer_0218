FILE = "log.txt"

def stats():
    try:
        with open(FILE) as f:
            lines = f.readlines()
            print("Loglar soni:", len(lines))
    except:
        print("log.txt yo'q")

stats()
