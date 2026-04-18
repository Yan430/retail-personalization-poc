import requests
import sys


def trans_amt(name, city):
  url = "https://jsonmock.hackerrank.com/api/transactions"

  m_cred_val = -1.0
  m_debt_val = -1.0
  r_cred_s = ""
  r_debt_s = ""
  current_page = 1
  total_pages = 1

  try:
    while current_page <= total_pages:
      query_url = url + "?page=" + str(current_page)
      response = requests.get(query_url, timeout=10)

      if response.status_code != 200:
        break

      data_json = response.json()
      if current_page == 1:
        total_pages = data_json.get('total_pages', 1)

      for record in data_json.get('data', []):
        if record['userName'] == name and record['location']['city'] == city:
          clean_amt = record['amount'].replace('$', '').replace(',', '')
          val = float(clean_amt)

          if record['txnType'] == 'credit':
            if val > m_cred_val:
              m_cred_val = val
              r_cred_s = record['amount']
          elif record['txnType'] == 'debit':
            if val > m_debt_val:
              m_debt_val = val
              r_debt_s = record['amount']

      current_page += 1

  except Exception as e:
    print("\nGot Exception: " + str(e))

  return [r_cred_s, r_debt_s]

#TEST_NAME = "Bob Martin"
#TEST_CITY = "Bourg"
# - run it as python ola_t1.py "Bob Martin" "Bourg"
if __name__ == "__main__":
  if len(sys.argv) >= 3:
    name_arg = sys.argv[1]
    city_arg = sys.argv[2]

    results = trans_amt(name_arg, city_arg)

    for line in results:
      print(line)
  else:
    print("Error: Please provide both Name and City.")