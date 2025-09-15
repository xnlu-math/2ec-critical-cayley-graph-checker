import numpy as np
from itertools import combinations, product

def get_support_row(matrix, k):
    """Get the support (nonzero coordinates) of the first row of a matrix."""
    first_row = matrix[k]  # Extract the k th row of the matrix
    support = np.nonzero(first_row)[0]  # Get indices of nonzero entries
    return support

def print_column_sums(matrix):
    """Print the column sums of a given matrix."""
    column_sums = np.sum(matrix, axis=0)  # Sum each column
    print("Column sums:", column_sums)
    print(f"Max = {max(column_sums)}, Min = {min(column_sums)}")

def check_all_binary_vectors(submatrix, k):
    """Check if the submatrix contains all binary vectors of length k."""
    required_vectors = np.array(list(product([0, 1], repeat=k)))  # All binary vectors of length k
    for vector in required_vectors:
        if not any(np.array_equal(vector, row) for row in submatrix):
            return False
    return True

def check_column_combinations(adj_matrix, k):
    """Check if for any combination of k columns, all binary vectors exist."""
    n = adj_matrix.shape[0]
    
    # Generate all combinations of k columns
    for col_indices in combinations(range(n), k):
        # Extract the submatrix corresponding to the selected columns
        submatrix = adj_matrix[:, col_indices]        
        
        rows_to_keep = [i for i in range(n) if i not in col_indices]
        filtered_submatrix = submatrix[rows_to_keep, :]
        
        # Check if all required binary vectors are present
        if not check_all_binary_vectors(filtered_submatrix, k):
            #print(col_indices, ":\n", filtered_submatrix)
            return False
    
    return True


def is_critical_2_ec(graph, check_column_combinations):
    """
    Checks if the graph is critical critical 2-ec.
    
    A graph is:
    - not 2-ec: returns -1
    - critical 2-ec: returns 1
    - 2-ec but not critical 2-ec: returns 0
    
    :param graph: The input graph (as a Sage graph object)
    :param check_column_combinations: A function that checks 2-ec
                                      based on the adjacency matrix
    :return: -1 if the graph is not 2-ec,
             1 if the graph is critical 2-ec,
             0 if the graph is 2-ec but not critical 2-ec.
    """
    # First, check if the original graph is 2-ec
    if not check_column_combinations(np.array(graph.adjacency_matrix()), 2):
        return -1  # The graph itself is not 2-ec
    
    # Now check if it remains 2-ec after deleting any vertex
    for i in graph.vertices():
        G_temp = graph.copy()  # Create a copy of the graph
        G_temp.delete_vertices([i])  # Delete vertex `i`
        
        # Check if the graph is still 2-ec after the deletion
        if check_column_combinations(np.array(G_temp.adjacency_matrix()), 2):
            return 0  # The graph is 2-ec, but not critical 2-ec
    
    # If deleting any vertex makes the graph NOT 2-ec, it is critical 2-ec
    return 1
