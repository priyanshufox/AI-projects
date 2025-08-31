import tiktoken
enc  = tiktoken.encoding_for_model("gpt-4o")

text = "Hello, how are you?"
tokens = enc.encode(text)
#[13225, 11, 1495, 553, 481, 30]
print(tokens)
decoded = enc.decode(tokens)
#Hello, how are you?
print(decoded)

