import spacy
#from spacy.cli import download

# #download('en_core_web_sm')
nlp = spacy.load('en_core_web_sm') # it will create an nlp pipeline in nlp variable
#
#
# print(nlp.pipe_names)
#
# doc = nlp("I will google about my university.") # the text is passed to nlp pipeline and it returns a doc object, that contains all components (tokens, pos_tags, find_grained_tags, entities etc for that text). now we can access those components using doc object.
#
# print(doc.text) # org text
#
# print(doc[0])   #tokens
# print(doc[-1])
# print(doc[-2])
# print(doc[-3])
# print(doc[0].pos_)  #course grained pos:: gives part of speech
#
# print(doc[0].tag_)  #fine-grained pos tag:: more detailed part of speech
#
# print(spacy.explain('PRP'))
#
# for word in doc:  #word is a token object
#     print(word, "--->", word.pos_, word.tag_, spacy.explain(word.tag_))
#
#
#
# #---------------------------------------word sense disambiguation--use of same word in diff meaning for examplke left in the doc1 and doc 2--------------------------it also captures tenses of the word.. present past etc------#
# doc1 = nlp("I left the room")
# for word in doc1:  #word is a token object
#     print(word.text, "--->", word.pos_, word.tag_, spacy.explain(word.tag_))
#
# doc2 = nlp("to the left of the room")
# for word in doc2:  #word is a token object
#     print(word.text, "--->", word.pos_, word.tag_, spacy.explain(word.tag_))
#
#     #visual representation of pos in spacy
#from spacy import displacy
#
# html = displacy.render(doc2, style="dep")
# with open("pos_visual.html", "w", encoding="utf-8") as f:
#     f.write(html)
#
# print("Visualization saved as pos_visual.html — open this in your browser.")


#exercise:
#remove all the spaces, punctuations, and etc words  using POS tagging:

my_text = """Digital marketing is the component of marketing that uses the Internet and online-based digital technologies such as desktop computers, mobile phones, and other digital media and platforms to promote products and services.[2][3]

It has significantly transformed  etc the way brands and businesses utilize technology for marketing since the 1990s and 2000s. As digital platforms became increasingly incorporated into marketing plans and everyday life,[4] and as people increasingly used digital devices instead of visiting physical shops,[5][6] digital marketing campaigns have become prevalent, employing combinations of methods. Some of these methods include: search engine optimization (SEO), search engine marketing (SEM), etc content marketing, influencer marketing, content automation, campaign marketing, data-driven marketing, e-commerce marketing, social media marketing, social media optimization, e-mail direct marketing, display advertising, e-books, and optical disks and games. Digital marketing extends to non-Internet channels that provide digital media, such as television, mobile phones (SMS and MMS), callbacks, and on-hold mobile ringtones.[7]

The extension to non-Internet channels differentiates digital marketing from online marketing.[8]"""

ndoc = nlp(my_text)
filtered_tokens = []

for token in ndoc:
    if token.pos_ not in ["PUNCT","SPACE","X"]:
        filtered_tokens.append(token)

print(filtered_tokens)

