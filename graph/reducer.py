from schemas.state import State


def reducer_node(state: State):

    """for i, item in enumerate(state["sections"]):
        print(f"{i} -> {type(item)} -> {repr(item)}")"""

    ordered_sections = [
        md
        for _, md in sorted(state["sections"], key=lambda x: x[0])
    ]

    body = "\n\n".join(ordered_sections)

    return {"final": body}