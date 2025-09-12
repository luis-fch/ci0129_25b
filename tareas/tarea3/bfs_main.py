from algoritmos import bfs

if __name__ == "__main__":
    start = bfs.random_state(10)
    print("Estado inicial:", start)

    t_bfs, sol_bfs, final_bfs = bfs.bfs(start)
    print("\n--- BFS ---")
    print("Tiempo:", t_bfs)
    print("Pasos:", len(sol_bfs) - 1 if sol_bfs else None)
    print("Estado final:", final_bfs)

    t_greedy, sol_greedy, final_greedy = bfs.greedy(start, bfs.h_manhattan)
    print("\n--- Greedy (Manhattan) ---")
    print("Tiempo:", t_greedy)
    print("Pasos:", len(sol_greedy) - 1 if sol_greedy else None)
    print("Estado final:", final_greedy)
