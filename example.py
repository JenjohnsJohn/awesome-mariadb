def levels(rows):
    result = {}
    for sku, count in rows:
        if type(count) is not int or count < 0:
            raise ValueError("invalid units")
        result[sku] = count
    return result


if __name__ == "__main__":
    assert levels([("A",3)] * 2) == {"A":3}
    assert levels([("A",3),("A",0)]) == {"A":0}
    assert levels([]) == {}
    print("All examples passed")
