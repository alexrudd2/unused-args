def main():
    print("Hello from unused-args!")


class Class:
    def foo(self, arg1, arg2):
        print(arg1)  # ARG002 Unused method argument: `arg2`

    def __aenter__(self, unused):  # ruff does not error, flake8 does
        return self

class Foo:
    async def __aenter__(self, *args):   # ruff does not error, flake8 does
        return self

class Bar:
    async def __aenter__(self, **kwargs):   # ruff does not error, flake8 does
        return self

class Baz:
    async def __aenter__(self):  # OK
        return self

if __name__ == "__main__":
    main()
