from functions.get_files_info import get_files_info


def main():
    result = get_files_info("calculator", ".")
    print("Result for current directory:")
    print(indent(result))
    print()

    result = get_files_info("calculator", "pkg")
    print("Result for 'pkg' directory:")
    print(indent(result))
    print()

    result = get_files_info("calculator", "/bin")
    print("Result for '/bin' directory:")
    print(indent(result))
    print()

    result = get_files_info("calculator", "../")
    print("Result for '../' directory:")
    print(indent(result))
    print()


def indent(text: str) -> str:
    return "\n".join(f"  {line}" for line in text.splitlines())


if __name__ == "__main__":
    main()
