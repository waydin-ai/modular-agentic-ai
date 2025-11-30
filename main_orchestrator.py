from orchestrator.pipeline import OrchestratorPipeline

if __name__ == "__main__":
    pipeline = OrchestratorPipeline()
    result = pipeline.run("climate risk models")

    print("=== Research Agent Output ===")
    print(result["research"]["summaries"])
    print(result["research"]["citations"])
    print(result["research"]["evaluation"])

    print("\n=== Analysis Agent Output ===")
    for model, res in result["analysis"].items():
        print(model, res)

    print("\n=== Portfolio Report ===")
    print(result["portfolio"]["report"])
    print(result["portfolio"]["evaluation"])
