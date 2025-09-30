from mypackage import myModule

def test_top_n():
  """Tests the top_n function.
  """
  assert myModule.top_n([8, 3, 2, 7, 4], 3) == [5, 4, 3], 'incorrect result for input [8, 3, 2, 7, 4], 3'
  assert myModule.top_n([1, 2, 3, 4, 5], 2) == [5, 4], 'incorrect result for input [1, 2, 3, 4, 5], 2'
  assert myModule.top_n([5, 4, 3, 2, 1], 4) == [5, 4, 3, 2], 'incorrect result for input [5, 4, 3, 2, 1], 4'
  assert myModule.top_n([1, 1, 1, 1, 1], 1) == [1], 'incorrect result for input [1, 1, 1, 1, 1], 1'
  assert myModule.top_n([], 3) == [], 'incorrect result for input [], 3'
  