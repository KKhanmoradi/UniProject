def is_triangle(a, b, c):

    return (a + b > c) and (b + c > a) and (a + c > b)


def triangle_type(a, b, c):

    if a == b == c:
        return "Motasavi-ol-azlaa"

    elif a == b or b == c or a == c:

        if a == b and abs(a**2 + b**2 - c**2) < 0.0001:
            return "Motasavi-ol-saqayn ghaem-ol-zavieh"
        elif b == c and abs(b**2 + c**2 - a**2) < 0.0001:
            return "Motasavi-ol-saqayn ghaem-ol-zavieh"
        elif a == c and abs(a**2 + c**2 - b**2) < 0.0001:
            return "Motasavi-ol-saqayn ghaem-ol-zavieh"
        else:
            return "Motasavi-ol-saqayn"

    elif (
        abs(a**2 + b**2 - c**2) < 0.0001
        or abs(b**2 + c**2 - a**2) < 0.0001
        or abs(a**2 + c**2 - b**2) < 0.0001
    ):
        return "Ghaem-ol-zavieh"
    else:
        return "Hichkodam"


def main():
    print("Lotfan tool-e se pāre khatt rā vared konid:")
    try:
        a = float(input("Tool-e pare khatt-e avval:"))
        b = float(input("Tool-e pare khatt-e dovvom:"))
        c = float(input("Tool-e pare khatt-e sevvom:"))

        if a <= 0 or b <= 0 or c <= 0:
            print("Khata Tool-e pare khatt-ha bayad mosbat bashand.")
            return

        if is_triangle(a, b, c):
            print("In se pare khatt mitavanad yek mosallas tashkil dahand.")
            print(f"Noe mosallas:{triangle_type(a, b, c)}")
        else:
            print("In se pare khatt mitavanad yek mosallas tashkil dahand.")

    except ValueError:
        print("Khata Lotfan adad-e motabar vared konid.")


if __name__ == "__main__":
    main()
