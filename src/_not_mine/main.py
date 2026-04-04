import json
import pathlib

import redis
import yaml


redisClient = redis.Redis(host = "localhost", port = 6379, db = 0, decode_responses = True)
hostName = "client1_vm_rhel9"
hostKey = f"ansible_facts_s1_{hostName}"
facts = str(redisClient.get(hostKey))
if facts:
	factsInJSON = json.loads(facts)
	payload = factsInJSON["__payload__"]
	factsInDict = json.loads(payload)
	with pathlib.Path("var/facts.json").open("w") as factsInJSONFile, pathlib.Path("var/facts.yaml").open("w") as factsInYAMLFile:
		json.dump(factsInDict, factsInJSONFile)
		factsInYAML = yaml.dump(factsInDict, default_flow_style = False, indent = 2)
		print(factsInYAML, file = factsInYAMLFile)
		print(factsInDict["ansible_memfree_mb"])
