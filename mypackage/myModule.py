def top_n(items, n):
    """Returns the top n items from a list in desc order.

    Args:
        items (list): A list of items.
        n (int): The number of top items to return.
  
    Returns:
        list: A list of the top n items in descending order.
  
    Example:
        >>> top_n([1, 3, 2, 5, 4], 3)
        [5, 4, 3]
    """
    for i in range(n):  # keep sorting until we have the top n items
        for j in range(len(items) - 1 - i):
            if items[j] > items[j + 1]:  # if this item is bigger than next item..
                items[j], items[j + 1] = items[j + 1], items[j]  # swap the two!
    
    # get last n items
    top_n = items[-n:]
            
    # return in descending order
    return top_n[::-1]
    # items.sort(reverse=True)
    # return items[:n]
