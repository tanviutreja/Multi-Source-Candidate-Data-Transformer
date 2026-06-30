import json

from models.schema import Candidate


def get_nested_value(data, path):
    """
    Retrieve nested values using dot notation.
    Example:
        emails.0
        phones.0
        full_name
    """

    current = data

    for part in path.split("."):

        if isinstance(current, list):
            current = current[int(part)]

        else:
            current = current.get(part)

        if current is None:
            return None

    return current


def project_candidate(candidate: Candidate, config_path: str):

    with open(config_path, "r", encoding="utf-8") as file:
        config = json.load(file)

    data = candidate.model_dump()

    output = {}

    for output_field, source_field in config.items():

        output[output_field] = get_nested_value(
            data,
            source_field
        )

    return output