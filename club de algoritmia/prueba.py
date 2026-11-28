# https://codeforces.com/contest/1512/problem/B

def solve(board: list[str]) -> list[str]:
    # Your code here
    pass

def read_from_input():
    t = int(input())
    for _ in range(t):
        n = int(input())
        board = [input().strip() for _ in range(n)]
        output = solve(board)
        for row in output:
            print(row)


if __name__ == "__main__":
    # Test cases
    input1 = [
      "..*.",
      "....",
      "*...",
      "....",
    ]
    output1 = [
      "*.*.",
      "....",
      "*.*.",
      "....",
    ]
    assert solve(input1) == output1, "Logic is incorrect"

    input2 = [
      "*.",
      ".*",
    ]
    output2 = [
      "**",
      "**",
    ]
    assert solve(input2) == output2, "Logic is incorrect"

    input3 = [
      ".*",
      ".*",
    ]
    output3 = [
      "**",
      "**",
    ]
    assert solve(input3) == output3, "Logic is incorrect"

    input4 = [
      ".....",
      "..*..",
      ".....",
      ".*...",
      ".....",
    ]
    output4 = [
      ".....",
      ".**..",
      ".....",
      ".**..",
      ".....",
    ]
    assert solve(input4) == output4, "Logic is incorrect"

    read_from_input()