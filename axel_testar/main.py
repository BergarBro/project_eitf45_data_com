import json


ip_file = "test.json"
filter_file = "ip.txt"

def main() :
    with open(ip_file, "r") as file:
        data = json.load(file)
        adress = [dic["Address B"] for dic in data]
        # adress += [dic["Address B"] for dic in data]
        adress = set(adress)
    print(adress)

    with open(filter_file, "w") as file :
        for i, ip in enumerate(adress) :
            file.write(f"!(ip.addr == {ip})")
            if i < len(adress) - 1 :
                file.write(" && ")

main()