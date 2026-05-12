import requests

def get_fact():
	url = "https://uselessfacts.jsph.pl/api/v2/facts/random"
	response = requests.get(url, timeout = 10)
	response.raise_for_status()
	return response.json()["text"]


if __name__ == "__main__":
	print(get_fact())

