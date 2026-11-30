"""Illustrative recovery benchmark, not validation of all 40 missions."""
import random, json, statistics
def trial(seed, replicas=3, failure=0.3, common=0.1):
    rng=random.Random(seed)
    shared=rng.random()<common
    return int(not shared and any(rng.random()>=failure for _ in range(replicas)))
def run(n=10000):
    return {str(k):statistics.mean(trial(i,k) for i in range(n)) for k in (1,2,3,5)}
if __name__=="__main__":
    print(json.dumps({"model":"toy independent replicas with common failure","trials":10000,"recovery":run()},indent=2))
