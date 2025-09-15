When I first set up my Django project, I ran into a lot of small problems that were confusing at first. One of the hardest parts was figuring out how URLs, views, and templates connect. I kept getting “Page not found (404)” errors because I either forgot to add the path in urls.py or I typed the wrong URL in the browser. I eventually fixed it by double-checking my urlpatterns and making sure both /home/ and /about/ had views and templates.

I also struggled with template inheritance. At first I put my base.html in the wrong folder and my {% extends %} line didn’t work, which gave me “TemplateDoesNotExist” errors. After moving the files to the correct templates/ folder and fixing the extends line, it finally worked.

Another thing I had to learn was Git. My commits kept including __pycache__ and other files I didn’t want, so I had to set up a .gitignore. Once I did that, my repo looked much cleaner. Overall, it was challenging, but I learned a lot about how Django is organized and why details like folder structure really matter.

Using AI really answered a lot of my questions, still I am working hard to not be too reliant on it.