import os
import django

# IMPORTANT: Replace 'your_project_name' with the actual name of your Django project's settings folder
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'your_project_name.settings')
django.setup()

from django.contrib.auth import get_user_model

fake_users = [
    # ... (paste the full list of 10 fake_users dictionaries here) ...
    {
        "username": "janesmith", "name": "Jane Smith", "email": "jane.smith@example.com", "bio": "Full-stack developer with a passion for building scalable web applications. MERN stack specialist.",
        "location": "San Francisco, USA", "phone_number": "+11234567890", "profile_picture": "users/profile_pictures/jane_smith.jpg", "github_url": "https://github.com/janesmith",
        "linkedin_url": "https://linkedin.com/in/janesmith", "portfolio_url": "https://janesmith.dev", "leetcode_url": "https://leetcode.com/janesmith", "skills": ["React", "Node.js", "MongoDB", "Express"],
        "interests": ["AI", "Machine Learning", "Data Science"], "experience_level": "advanced", "role": "participant", "total_hackathons_participated": 12, "total_hackathons_organized": 0,
        "hackathons_won": 4, "average_rating": 4.85, "availability_status": True,
    },
    {
        "username": "alexchen", "name": "Alex Chen", "email": "alex.chen@example.com", "bio": "Organizer of the annual CodeFest event. Passionate about fostering tech communities.", "location": "Taipei, Taiwan",
        "phone_number": "+886912345678", "profile_picture": "users/profile_pictures/alex_chen.jpg", "github_url": "https://github.com/alexchen", "linkedin_url": "https://linkedin.com/in/alexchen",
        "portfolio_url": "", "leetcode_url": "", "skills": ["Event Management", "Community Building", "Public Speaking"], "interests": ["EdTech", "Open Source"], "experience_level": "advanced",
        "role": "organizer", "total_hackathons_participated": 5, "total_hackathons_organized": 8, "hackathons_won": 1, "average_rating": 4.50, "availability_status": True,
    },
    {
        "username": "priyapatel", "name": "Priya Patel", "email": "priya.patel@example.com", "bio": "UI/UX designer focused on creating intuitive and beautiful user experiences. Loves Figma and Webflow.",
        "location": "Mumbai, India", "phone_number": "+919876543210", "profile_picture": "users/profile_pictures/priya_patel.jpg", "github_url": "https://github.com/priyapatel",
        "linkedin_url": "https://linkedin.com/in/priyapatel", "portfolio_url": "https://priyapatel.design", "leetcode_url": "", "skills": ["Figma", "UI/UX Design", "Prototyping", "HTML/CSS"],
        "interests": ["Design Systems", "Accessibility", "Mobile Apps"], "experience_level": "intermediate", "role": "participant", "total_hackathons_participated": 6, "total_hackathons_organized": 0,
        "hackathons_won": 2, "average_rating": 4.70, "availability_status": False,
    },
    {
        "username": "mikeroberts", "name": "Mike Roberts", "email": "mike.roberts@example.com", "bio": "Backend developer specializing in Django and Python. Building robust APIs is my jam.",
        "location": "London, UK", "phone_number": "+442012345678", "profile_picture": "users/profile_pictures/mike_roberts.jpg", "github_url": "https://github.com/mikeroberts",
        "linkedin_url": "https://linkedin.com/in/mikeroberts", "portfolio_url": "", "leetcode_url": "https://leetcode.com/mikeroberts", "skills": ["Python", "Django", "PostgreSQL", "REST APIs"],
        "interests": ["FinTech", "DevOps", "Cybersecurity"], "experience_level": "advanced", "role": "admin", "total_hackathons_participated": 20, "total_hackathons_organized": 3,
        "hackathons_won": 7, "average_rating": 4.95, "availability_status": True,
    },
    {
        "username": "emilycarter", "name": "Emily Carter", "email": "emily.carter@example.com", "bio": "Computer science student eager to learn and collaborate on exciting projects. Beginner in React and Node.",
        "location": "Toronto, Canada", "phone_number": "+14165550123", "profile_picture": "users/profile_pictures/emily_carter.jpg", "github_url": "https://github.com/emilycarter",
        "linkedin_url": "https://linkedin.com/in/emilycarter", "portfolio_url": "", "leetcode_url": "https://leetcode.com/emilycarter", "skills": ["JavaScript", "HTML", "CSS"],
        "interests": ["Web Development", "Game Development"], "experience_level": "beginner", "role": "participant", "total_hackathons_participated": 2, "total_hackathons_organized": 0,
        "hackathons_won": 0, "average_rating": 4.10, "availability_status": True,
    },
    {
        "username": "samuelgreen", "name": "Samuel Green", "email": "samuel.green@example.com", "bio": "DevOps engineer with a focus on cloud infrastructure and CI/CD pipelines.", "location": "Austin, USA",
        "phone_number": "+15125550187", "profile_picture": "users/profile_pictures/samuel_green.jpg", "github_url": "https://github.com/samuelgreen", "linkedin_url": "https://linkedin.com/in/samuelgreen",
        "portfolio_url": "https://samuelgreen.io", "leetcode_url": "", "skills": ["AWS", "Docker", "Kubernetes", "Terraform"], "interests": ["Cloud Native", "Site Reliability", "Automation"],
        "experience_level": "advanced", "role": "participant", "total_hackathons_participated": 8, "total_hackathons_organized": 1, "hackathons_won": 3, "average_rating": 4.80, "availability_status": False,
    },
    {
        "username": "chloewilliams", "name": "Chloe Williams", "email": "chloe.williams@example.com", "bio": "Frontend developer who loves creating beautiful animations and user-friendly interfaces with Vue.js.",
        "location": "Sydney, Australia", "phone_number": "+61298765432", "profile_picture": "users/profile_pictures/chloe_williams.jpg", "github_url": "https://github.com/chloewilliams",
        "linkedin_url": "https://linkedin.com/in/chloewilliams", "portfolio_url": "https://chloewilliams.dev", "leetcode_url": "", "skills": ["Vue.js", "Nuxt.js", "Tailwind CSS", "JavaScript"],
        "interests": ["Creative Coding", "Jamstack", "Web Performance"], "experience_level": "intermediate", "role": "participant", "total_hackathons_participated": 4, "total_hackathons_organized": 0,
        "hackathons_won": 1, "average_rating": 4.65, "availability_status": True,
    },
    {
        "username": "davidlee", "name": "David Lee", "email": "david.lee@example.com", "bio": "Data scientist passionate about turning data into actionable insights. Proficient in Python, R, and SQL.",
        "location": "Seoul, South Korea", "phone_number": "+821012345678", "profile_picture": "users/profile_pictures/david_lee.jpg", "github_url": "https://github.com/davidlee",
        "linkedin_url": "https://linkedin.com/in/davidlee", "portfolio_url": "", "leetcode_url": "https://leetcode.com/davidlee", "skills": ["Python", "Pandas", "Scikit-learn", "TensorFlow"],
        "interests": ["Big Data", "Natural Language Processing", "AI Ethics"], "experience_level": "intermediate", "role": "participant", "total_hackathons_participated": 7, "total_hackathons_organized": 0,
        "hackathons_won": 2, "average_rating": 4.75, "availability_status": True,
    },
    {
        "username": "sophiamiller", "name": "Sophia Miller", "email": "sophia.miller@example.com", "bio": "Event manager for tech conferences and hackathons. I handle logistics, sponsorships, and ensure a great experience for all.",
        "location": "Berlin, Germany", "phone_number": "+4915123456789", "profile_picture": "users/profile_pictures/sophia_miller.jpg", "github_url": "https://github.com/sophiamiller",
        "linkedin_url": "https://linkedin.com/in/sophiamiller", "portfolio_url": "", "leetcode_url": "", "skills": ["Project Management", "Marketing", "Sponsorships"],
        "interests": ["Tech Community", "Startups", "Innovation"], "experience_level": "advanced", "role": "organizer", "total_hackathons_participated": 3, "total_hackathons_organized": 15,
        "hackathons_won": 0, "average_rating": 4.90, "availability_status": True,
    },
    {
        "username": "liwei", "name": "Li Wei", "email": "li.wei@example.com", "bio": "Mobile developer with experience in both native iOS (Swift) and cross-platform (React Native) development.",
        "location": "Shanghai, China", "phone_number": "+8613812345678", "profile_picture": "users/profile_pictures/li_wei.jpg", "github_url": "https://github.com/liwei",
        "linkedin_url": "https://linkedin.com/in/liwei", "portfolio_url": "https://liwei.dev", "leetcode_url": "https://leetcode.com/liwei", "skills": ["Swift", "React Native", "Firebase", "iOS Development"],
        "interests": ["Mobile UI/UX", "AR/VR", "Internet of Things (IoT)"], "experience_level": "intermediate", "role": "participant", "total_hackathons_participated": 9, "total_hackathons_organized": 0,
        "hackathons_won": 3, "average_rating": 4.88, "availability_status": False,
    },
]

User = get_user_model()

for user_data in fake_users:
    if not User.objects.filter(email=user_data['email']).exists():
        user = User.objects.create_user(
            username=user_data['username'],
            email=user_data['email'],
            password='password123'
        )
        for key, value in user_data.items():
            if key not in ['username', 'email', 'password']:
                setattr(user, key, value)
        user.save()
        print(f"Successfully created user: {user.email}")
    else:
        print(f"User with email {user_data['email']} already exists. Skipping.")