def parse_number(raw):
    try:
        return float(raw)
    except ValueError:
        raise ValueError(f"Invalid number: '{raw}'")

def calculate(a, op, b):
    if op=="+":
        return a+b
    elif op == "-":
        return a-b
    elif op == "*":
        return a*b
    elif op == "/":
        return a/b
    else:
        raise ValueError(f"Unknown operator: {op}")

def run(ask=input, out=print):
    while True:
        line=ask("Enter the question(or q to quit): ").strip()
        if line.lower() in ("q","quit"):
            break

        tokens = line.split()
        if len(tokens)!=3:
            out("Excpected: number operator number")
            continue

        raw_a, op, raw_b = tokens

        try:
            a = parse_number(raw_a)
            b = parse_number(raw_b)
            result = calculate(a, op, b)
        except ZeroDivisionError:
            out("Cannot divide by zero")
        except ValueError as error:
            out(str(error))
        else:
            # Dacă rezultatul e număr întreg (ex: 15.0), îl afișăm fără .0
            if result.is_integer():
                result = int(result)
            out(f"{raw_a} {op} {raw_b} = {result}")



if __name__ == "__main__":
    run()

