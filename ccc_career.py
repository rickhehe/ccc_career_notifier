import hassapi as hass

import re
from datetime import datetime
import csv

import requests
from bs4 import BeautifulSoup

HEADERS = {'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/94.0.4606.81 Safari/537.36'}

KEYWORD = r'data'
BASE_URL = r'https://www.cccjobs.co.nz'
URL = f'{BASE_URL}/search-result?search=kw-{KEYWORD}'

HISTORY = r"/config/apps/ccc_career/history.csv"

class Ccc_career(hass.Hass):

    def initialize(self):

        self.run_every(
            self.stream,
            'now',
            600  # 600 seconds = 10 minutes   
        )

    def get_response(self, url):

        return requests.get(
            url=url,
            headers=HEADERS
        )

    def get_soup(self, url):
        
        r = self.get_response(url)
        
        return BeautifulSoup(r.content, 'html.parser')

    def send_email_to(self, title='rickhehe', message=''):
        
        self.call_service(
            'notify/<name_of_the_notify_service> ',
            message=message,
            title=title,
        )

    def get_job_id(self, url):
    
        pat = re.compile(r'\d+(?=\.)')
        match = pat.search(url)
        if match:
            return match.group()
        return None

    @property
    def job_id_history(self):
        
        with open(HISTORY, 'r', newline='') as f:

            reader = csv.DictReader(f)
            
            job_ids = [int(row['job_id']) for row in reader]

            return job_ids

    def append_history(self, a_record):
        
        # Append recorcd to HISTORY.
        with open(HISTORY, 'a', newline='') as f:

            fieldnames = ['job_id', 'job_title', 'url', 'timestamp']
            writer =csv.DictWriter(f, fieldnames=fieldnames)
            writer.writerow(a_record)

    def get_jobs(self):

        soup = self.get_soup(URL)

        jobs = soup.find_all('div', class_='jobItem')
    
        return jobs

    def get_content(self, link):

        try:
            soup = self.get_soup(link)

            content = soup.find('div', class_='content')
    
            return content.text.strip()

        except Exception as e:
            return e

    def stream(self, kwargs):

        jobs = self.get_jobs()

        # Iterate from the smallest number.
        for i,tem in enumerate(jobs):
            
            t = tem.find(
                'a',
                {'href':True}
            )

            url = f"{BASE_URL}{t['href']}"
            job_id = int(self.get_job_id(url))
            job_title = f'CCC {t.text}'

            message = f'{job_id} {job_title}'

            if not job_id in self.job_id_history:
                self.append_history(
                    {
                        'job_id':job_id,
                        'job_title':job_title,
                        'url':url,
                        'timestamp':datetime.now()
                    }
                )

                self.send_email_to(
                    title=message,
                    message=f'{url}',
                )
