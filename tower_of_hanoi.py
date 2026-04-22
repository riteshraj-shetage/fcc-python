def hanoi_solver(n):
    rods = {
        'A': list(range(n, 0, -1)),
        'B': [],
        'C': []
    }

    history = []

    def format_state():
        return f"{rods['A']} {rods['B']} {rods['C']}"

    def move(n, source, target, auxiliary):
        if n > 0:
            move(n - 1, source, auxiliary, target)

            disk = rods[source].pop()
            rods[target].append(disk)
            history.append(format_state())

            move(n - 1, auxiliary, target, source)

    history.append(format_state())

    move(n, 'A', 'C', 'B')

    return "\n".join(history)
