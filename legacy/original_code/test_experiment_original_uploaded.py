import numpy as np
from psychoagent_bica_experiment import (
    ExperimentConfig,
    build_scenarios,
    retrieve_for_variant,
    validate_experiment_design,
)


def test_design_and_retrieval_shapes():
    validation = validate_experiment_design()
    assert validation["valid"]
    assert validation["planned_runs"] == 27
    cfg = ExperimentConfig()
    rng = np.random.default_rng(42)
    scenarios = build_scenarios()
    cache = {"scenarios": {}}
    for s in scenarios:
        cache["scenarios"][s.scenario_id] = {
            "conscious": rng.normal(size=(len(s.conscious_memories), 32)),
            "affective": rng.normal(size=(len(s.affective_memories), 32)),
        }
        q = rng.normal(size=32)
        for variant in cfg.variants:
            retrieved, trace = retrieve_for_variant(s, variant, q, cache, cfg)
            assert len(retrieved) == 20
            assert len({x["memory_id"] for x in retrieved}) == 20
            if variant != "single_memory_rag":
                assert sum(x["memory_type"] == "conscious" for x in retrieved) == 10
                assert sum(x["memory_type"] == "affective" for x in retrieved) == 10


if __name__ == "__main__":
    test_design_and_retrieval_shapes()
    print("All offline tests passed.")
