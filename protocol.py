def handle_message(message: str) -> str:
    parts = message.strip().split()

    if not parts:
        return "ERROR empty message"

    command = parts[0].upper()

    if command == "PING":
        return "PONG"

    if command == "ECHO":
        return " ".join(parts[1:])

    if command == "UPPER":
        return " ".join(parts[1:]).upper()

    if command == "ADD":
        if len(parts) != 3:
            return "ERROR invalid arguments"
        try:
            return str(int(parts[1]) + int(parts[2]))
        except ValueError:
            return "ERROR invalid arguments"

    return "ERROR unknown command"
