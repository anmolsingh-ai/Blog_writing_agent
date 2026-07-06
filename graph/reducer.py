from schemas.state import State


def reducer(state: State) -> dict:
    title = state['plan'].blog_title
    body = "\n\n".join(state['sections']).strip()

    final_md = f"# {title}\n\n{body}\n"

    return {"final": final_md}