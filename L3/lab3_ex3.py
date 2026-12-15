import copy


def main():
    echipe_initiale = [["Ana", "Vlad"], ["Mara", "Radu"]]

    echipe_alias = echipe_initiale
    echipe_shallow = copy.copy(echipe_initiale)
    echipe_deep = copy.deepcopy(echipe_initiale)

    echipe_shallow[0].append("Sorin")
    echipe_alias.append(["Ion", "Ioana"])

    print("echipe_initiale:", echipe_initiale)
    print("echipe_alias:   ", echipe_alias)
    print("echipe_shallow: ", echipe_shallow)
    print("echipe_deep:    ", echipe_deep)
    print("initiale[0] is shallow[0]:", echipe_initiale[0] is echipe_shallow[0])
    print("initiale[0] is deep[0]:", echipe_initiale[0] is echipe_deep[0])


if __name__ == "__main__":
    main()
