from converters import UsdCnyConverter, UsdEurConverter, UsdGbpConverter, UsdRubConverter


def read_amount() -> float:
    return float(input("Enter amount in USD:\n"))


def main() -> None:
    amount = read_amount()
    converters = [
        UsdRubConverter(),
        UsdEurConverter(),
        UsdGbpConverter(),
        UsdCnyConverter(),
    ]

    for converter in converters:
        print(f"{amount} USD to {converter.target_currency}: {converter.convert(amount):.2f}")


if __name__ == "__main__":
    main()
