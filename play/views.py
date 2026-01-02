from django.shortcuts import redirect, render
from django.http import HttpResponse
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

from play.scraper import scrape
str1=''
scraped_jobs = []
# Create your views here.
def say_hello(request):
    return HttpResponse('hello world')
def hi_say(request):
    str1=scrape('somnath')
    return render(request,'hello.html',{'name':str1})
def htmlreq(request):
    return render(request,'hello.html',{'name':str1})
def my_view(request):
    # The render function loads the template and returns an HttpResponse object
    return render(request, 'first.html')
def form(request):
    if request.method == 'POST':
        job_title = request.POST.get('job_title')
        job_title1=job_title.replace(" ", "-")
        location = request.POST.get('location')
        location1=location.replace(" ", "-")
        para=job_title1+"-dot-jobs-"+location1
        scraping(para)
        return render(request,'hello.html',{'name':scraped_jobs}) 
        # Process the data (e.g., save to database)
       # return redirect('/')
    # ... handle GET request ...
def scraping(request):
     #if request.method == 'POST':
        # item_name = request.POST.get('item_name')
        #print(item_name)
        url="https://www.naukri.com/"+request
        driver = webdriver.Chrome()
        driver.implicitly_wait(10) 
        # 2. Navigate to the target web page
        driver.get(url) # Replace with the actual 
        
        job_elements = driver.find_elements(By.CSS_SELECTOR, ".srp-jobtuple-wrapper") # This XPath is an example based on common structure

       # scraped_jobs = []
        print(len(job_elements))
        for job in job_elements:
            try:
              title = job.find_element(By.CSS_SELECTOR, "a.title").text
              company = job.find_element(By.CSS_SELECTOR, ".comp-name").text
              location = job.find_element(By.CSS_SELECTOR, ".locWdth").text
              experience = job.find_element(By.CSS_SELECTOR, ".expwdth").text
              link = job.find_element(By.CSS_SELECTOR, ".title").get_attribute('href')
              print(title)
              print(company)
              print(location)
              print(link)
              scraped_jobs.append({
                'Title': title,
                'Company': company,
                'Location': location,
                'Experience':experience,
                'Link': link
                })

              
                   
            # Extract data using XPaths or class names relative to the job element
              """
               
              
               
               link = job.find_element(By.XPATH, ".//a[@class='title']").get_attribute('href')

              
            except Exception as e:
            # Handle cases where an element might be missing for a specific job card
             print(f"Error extracting data for a job: {e}")
             continue
"""
            except Exception as e:
            # Handle cases where an element might be missing for a specific job card
             print(f"Error extracting data for a job: {e}")
             continue

       # return render(request,'hello.html',{'name':scraped_jobs})    
    # Close the browser window
        driver.quit()