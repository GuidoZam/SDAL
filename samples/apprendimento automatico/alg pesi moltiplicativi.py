import numpy as np

def multiplicative_weights_algorithm(losses, eta, max_iterations=100):
    n = len(losses[0])
    # Initialize weights uniformly
    weights = np.ones(n) / n
    for t in range(max_iterations):
      # Choose an action based on current weights
      choice = np.random.choice(n, p = weights)
      # Observe the loss for the chosen action
      loss = losses[choice]
      # Update weights based on the observed loss
      weights *= np.exp(-eta * loss)
      # Normalize the weights to sum to 1
      weights /= weights.sum()
    return weights

# Example usage
losses = np.array([
    [0.1, 0.2, 0.3],
    [0.3, 0.2, 0.1],
    [0.2, 0.3, 0.1]
])

# Set the learning rate for the multiplicative weights algorithm
eta = 0.5
final_weights = multiplicative_weights_algorithm(losses, eta)
print("Final weights:", final_weights)