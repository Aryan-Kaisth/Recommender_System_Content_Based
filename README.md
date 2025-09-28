# 🎬 Content Based Movie Recommender System

![Movie Recommender Screenshot](assets/screenshot.png)

---

## **Overview**

The **Content Based Movie Recommender System** is an advanced, professional-grade web application designed to help users discover movies similar to their favorite selections. Leveraging modern machine learning and natural language processing techniques, this system provides personalized movie recommendations in real-time.

Built with **FastAPI and Pydantic**, the application provides a **fast, asynchronous, and scalable API backend**, while the frontend is sleek, minimalistic, and user-friendly. The system follows a **modular, industry-level architecture** with reusable components and pipelines, ensuring maintainability, scalability, and ease of future enhancements.

---

## **EDA**

Along with building the recommendation pipeline, I also performed Exploratory Data Analysis (EDA) on the dataset. This included cleaning missing values, analyzing the distribution of genres, cast, and keywords,etc and performing text preprocessing to ensure the data was consistent and well-prepared for the recommendation model.

## **Features**

- **Content-Based Recommendations**  
  Uses a similarity matrix derived from movie metadata such as cast, genres, and keywords to recommend movies similar to a user's selection.

- **Dynamic Movie Posters**  
  Integrates with the **OMDb API** to fetch posters for recommended movies. If a poster is unavailable, a **fallback image** ensures a consistent UI.

- **Sleek Frontend Design**  
  Aesthetic dark theme with:
  - Gradient background  
  - Rounded dropdowns and buttons  
  - Hover effects on recommendation cards  
  - Responsive layout with horizontal scroll for recommended movies

- **Robust Backend**  
  - **FastAPI + Pydantic** for async validation and request handling  
  - Modular pipelines and components for industry-standard architecture  
  - Logging and custom exception handling for maintainable code

- **NLP & Machine Learning Powered**  
  - Uses **Scikit-learn** for similarity calculations (TF-IDF, cosine similarity)  
  - **NLTK** and **SpaCy** for text preprocessing, tokenization, lemmatization, and stopwords removal