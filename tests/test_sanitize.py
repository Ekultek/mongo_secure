from mongo_secure import (
    sanitize,
    replace_blocked_mongo_operators
)


def test_replaces_basic_string():
    assert replace_blocked_mongo_operators("$toInt") == "_toInt"


def test_does_not_replace_safe_strings():
    assert replace_blocked_mongo_operators("$notARealOperator") == "$notARealOperator"


def test_replaces_dict_keys_and_values():
    assert replace_blocked_mongo_operators({"$set": "$toInt"}) == {"_set": "_toInt"}


def test_replace_nested_structures():
    value = {
        "$set": {
            "items": ["$where", ("$eq", {"$gt": "$lt"})],
            "operators": {"$or", "$and"},
        }
    }
    assert replace_blocked_mongo_operators(value) == {
        "_set": {
            "items": ["_where", ("_eq", {"_gt": "_lt"})],
            "operators": {"_or", "_and"},
        }
    }


def test_decorator_replacements():
    @sanitize("payload")
    def process(payload):
        return payload

    assert process({"$set": "$toInt"}) == {"_set": "_toInt"}


def test_decorator_leaves_safe_args():
    @sanitize("payload")
    def process(payload):
        return payload

    assert process("test") == "test"
