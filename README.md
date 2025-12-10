```
flake8 main.py
main.py:6:25: U100 Unused argument 'arg2'
main.py:9:26: U100 Unused argument 'unused'
main.py:13:33: U100 Unused argument 'args'
main.py:17:34: U100 Unused argument 'kwargs'
```

```
 ruff --version
ruff 0.14.8

ruff check
ARG002 Unused method argument: `arg2`
 --> main.py:6:25
  |
5 | class Class:
6 |     def foo(self, arg1, arg2):
  |                         ^^^^
7 |         print(arg1)  # ARG002 Unused method argument: `arg2`
  |

Found 1 error.
```