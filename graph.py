import networkx

class Node():
    def __init__(self, value=None):
        self.value = value
        self.neighbors = []
        self.domain = set(range(1, 10))
        

    def add_neighbor(self, neighbor):
        self.neighbors.append(neighbor)

    def set_value(self, value):
        self.value = value

    def __repr__(self):
        return f"Node({self.value})"

class SudokuGraph():
    def __init__(self):
        self.board = [[Node() for _ in range(9)] for _ in range(9)]

    def __repr__(self):
        lines = []
        lines.append("┌───────┬───────┬───────┐")
        
        for i in range(9):
            if i == 3 or i == 6:
                lines.append("├───────┼───────┼───────┤")
            
            row = "│ "
            for j in range(9):
                value = self.board[i][j].value
                cell = str(value) if value is not None else "."
                row += cell + " "
                
                if j == 2 or j == 5:
                    row += "│ "
            row += "│"
            lines.append(row)
        
        lines.append("└───────┴───────┴───────┘")
        return "\n".join(lines)
    

if __name__ == "__main__":
    graph = SudokuGraph()
    print(graph)