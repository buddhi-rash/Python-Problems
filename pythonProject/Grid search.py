def gridSearch(G, P):
    # Write your code here
    def grid_match(g_m, P):
        for i in range(r):
            for j in range(c):
                if g_m[i][j] != P[i][j]:
                    return False

        return True

    def mother_g(G, i, j):
        g_m = []
        for i_1 in range(r):
            g_m_r = []
            for j_1 in range(c):
                g_m_r.append(G[i + i_1][j + j_1])
            g_m.append(g_m_r)
        return g_m

    for i in range(R - r + 1):
        for j in range(C - c + 1):
            if G[i][j] == P[0][0] and G[i][j + c - 1] == P[0][c - 1] and G[i + r - 1][j] == P[r - 1][0]:
                g_m = mother_g(G, i, j)
                if grid_match(g_m, P):
                    return "YES"

    return "NO"

t = int(input().strip())

for t_itr in range(t):
    first_multiple_input = input().rstrip().split()

    R = int(first_multiple_input[0])

    C = int(first_multiple_input[1])

    G = []

    for _ in range(R):
        G_item = input()
        G.append(G_item)

    second_multiple_input = input().rstrip().split()

    r = int(second_multiple_input[0])

    c = int(second_multiple_input[1])

    P = []

    for _ in range(r):
        P_item = input()
        P.append(P_item)

    result = gridSearch(G, P)
