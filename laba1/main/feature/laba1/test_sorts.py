from sorts import merge_sort, quick_sort

def test_merge_sort_basic():
    assert merge_sort([3,1,2]) == [1,2,3]

def test_quick_sort_basic():
    assert quick_sort([3,1,2]) == [1,2,3]

def test_empty():
    assert merge_sort([]) == []
    assert quick_sort([]) == []

def test_single():
    assert merge_sort([1]) == [1]

def test_duplicates():
    assert quick_sort([2,2,1]) == [1,2,2]