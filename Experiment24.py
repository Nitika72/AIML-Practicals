# Experiment 24: Write a Python program to implement Alpha-Beta Pruning and demonstrate its improved efficiency over plain Min-Max search on a given game tree.

tree = [
    [3, 5],
    [6, 9],
    [1, 2],
    [0, -1]
]

count = 0

def alpha_beta(depth, node, alpha, beta, maximizing):
    global count

    if depth == 2:
        count += 1
        return tree[node][0]

    if maximizing:
        best = -float("inf")

        for i in range(2):
            value = alpha_beta(
                depth + 1,
                node * 2 + i,
                alpha,
                beta,
                False
            )

            best = max(best, value)
            alpha = max(alpha, best)

            if beta <= alpha:
                break

        return best

    else:
        best = float("inf")

        for i in range(2):
            value = alpha_beta(
                depth + 1,
                node * 2 + i,
                alpha,
                beta,
                True
            )

            best = min(best, value)
            beta = min(beta, best)

            if beta <= alpha:
                break

        return best


# Correct binary game tree represented as leaf values
tree = [3, 5, 6, 9, 1, 2, 0, -1]

def minimax(depth, index, maximizing):
    global count
    count += 1

    if depth == 3:
        return tree[index]

    if maximizing:
        return max(
            minimax(depth + 1, index * 2, False),
            minimax(depth + 1, index * 2 + 1, False)
        )
    else:
        return min(
            minimax(depth + 1, index * 2, True),
            minimax(depth + 1, index * 2 + 1, True)
        )


count = 0
minimax_result = minimax(0, 0, True)
minimax_count = count

def alpha_beta_search(depth, index, alpha, beta, maximizing):
    global count
    count += 1

    if depth == 3:
        return tree[index]

    if maximizing:
        best = -float("inf")

        for i in range(2):
            value = alpha_beta_search(
                depth + 1, index * 2 + i,
                alpha, beta, False
            )

            best = max(best, value)
            alpha = max(alpha, best)

            if beta <= alpha:
                break

        return best

    else:
        best = float("inf")

        for i in range(2):
            value = alpha_beta_search(
                depth + 1, index * 2 + i,
                alpha, beta, True
            )

            best = min(best, value)
            beta = min(beta, best)

            if beta <= alpha:
                break

        return best


count = 0
alpha_beta_result = alpha_beta_search(
    0, 0, -float("inf"), float("inf"), True
)
alpha_beta_count = count

print("Min-Max Result:", minimax_result)
print("Min-Max Nodes Visited:", minimax_count)

print("\nAlpha-Beta Result:", alpha_beta_result)
print("Alpha-Beta Nodes Visited:", alpha_beta_count)