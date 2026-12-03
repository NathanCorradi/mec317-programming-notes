import json



def main():
    #read data into memory
    with open("machines.json", "r") as file:
        data = json.load(file)

    #update, mainpulat, append, analyze
    #keep the structure intact to extent that you need to keep it
    for machine in data["machines"]:
        if machine["id"] == "M001":
            machine["temperature"] = 100

    with open("machines.json", "w") as file:
            json.dump(data, file)



if __name__ == "__main__":
    main()