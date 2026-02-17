from datasets import load_dataset


def load_movielens():
    ds = load_dataset("ashraq/movielens_ratings")
    return ds["train"].to_pandas()
