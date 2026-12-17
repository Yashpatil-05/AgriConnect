from werkzeug.security import generate_password_hash, check_password_hash

#Original Password
password="rahul123"

#Generate hashed password 
hashed_password= generate_password_hash(password)

print("Original Password:", password)
print("Hashed Password:",hashed_password)

#verifying password
result= check_password_hash(hashed_password,"rahul123")

print("Password correct:",result)