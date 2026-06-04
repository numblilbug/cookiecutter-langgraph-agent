from dotenv import load_dotenv

load_dotenv()  # must run before imports that read env

from {{ cookiecutter.package_name }}.graph.graph import build_graph


def main() -> None:
    graph = build_graph()
    result = graph.invoke({"messages": []})
    print(result)


if __name__ == "__main__":
    main()
