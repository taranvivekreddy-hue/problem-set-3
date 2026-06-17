import inflect

p = inflect.engine()

def main():
    names = []

    while True:
        try:
            name = input("Name: ")
            names.append(name)
        except EOFError:
            break

    farewell = p.join(names, final_sep=", and ")
    print(f"Adieu, adieu, to {farewell}")


if __name__ == "__main__":
    main()