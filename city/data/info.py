"""The counts shown on the page, and the names of public buildings with the centre each is drawn at."""
import json
json.dump({'stats':json.load(open('stats.json')),'named':json.load(open('named.json'))},open('out/info.json','w'),ensure_ascii=False,separators=(',',':'))
