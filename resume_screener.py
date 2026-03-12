from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

def read_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def screen_resumes():
    job_desc = read_file('job_description.txt')
    
    resumes = []
    filenames = []
    
    for filename in os.listdir('resumes'):
        if filename.endswith('.txt'):
            filepath = os.path.join('resumes', filename)
            resumes.append(read_file(filepath))
            filenames.append(filename)
    
    documents = [job_desc] + resumes
    
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)
    
    similarities = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()
    
    results = list(zip(filenames, similarities))
    results.sort(key=lambda x: x[1], reverse=True)
    
    print("\n=== Resume Screening Results ===\n")
    for filename, score in results:
        print(f"{filename}: {score:.4f}")

if __name__ == "__main__":
    screen_resumes()
