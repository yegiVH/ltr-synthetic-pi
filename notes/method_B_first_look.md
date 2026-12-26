Records with no problem : 17 / 20  
Values included exactly: 65 / 68  96%
Missing: 3 (B012 EMAIL, B015 NAME, B018 NAME)  
Changed: 0  

## setup  
model = `llama3.1:latest`  
temperature = 0.7  
seed = 1-20  
prompt = v5  
N = 20 (paired with A001-A020)  

## errors
- B001: email used like a shop
- B005: the address reads as the company's
- B018: delivery "on my phone number" 
- B019: the phone number could be the company's  
- B015: invented "order number 1234"
- B014: a ticket written like an email

## style
- 16/20 start with "I am / I'm writing"  



