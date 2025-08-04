from fastapi import FastAPI
from routers import profile, education, skills, experience, contact, profeshional_note, stats
from data import profile as p, education as e, skills as s, experience as ex, contact as c, profeshional_Note as pn, stats as sd

from fastapi.staticfiles import StaticFiles


app = FastAPI(
    title="Student Developer API",
    version="2.0.0"
)

@app.get("/")
async def root():
    return {"message": "welcome to my personal api",
             "metadata": {
            "apiVersion": "2.0.0",
            "lastUpdated": "2025-08-04T08:53:54.141Z",
            "dataCompleteness": "100%",
            "profileStatus": "Active",
            "verificationStatus": "Verified Student",
            "dataSource": "Official Profile Information",
            "updateFrequency": "Weekly",
            "nextUpdate": "2025-08-11T08:53:54.141Z",
            "endpoints": {
                "fullData": "/full_data",
                "ogImage": "/images/og-image.png",
                "profile": "/images/profile",
                "education": "/education",
                "skills": "/skills",
                "experience": "/experience",
                "contact": "/contact",
                "stats": "/stats",
                "professional_note": "/professional_note"
            },
            "socialMedia": {
                "ogImage": "/images/og-image.png",
                "profileImage": "/images/suhail-profile.png",
                "shareableProfile": True
            }
            
            }}

# Serve the static directory at "/images"
app.mount("/images", StaticFiles(directory="static"), name="static")
app.mount("/images", StaticFiles(directory="static"), name="static")

# Mount all individual routers
app.include_router(profile.router)
app.include_router(education.router)
app.include_router(skills.router)
app.include_router(experience.router)
app.include_router(contact.router)
app.include_router(profeshional_note.router)
app.include_router(stats.router)

# Optional: one full API route
@app.get("/full_data")
def get_full_data():
    return {
        **p.profile_data,
        **e.education_data,
        **s.skills_data,
        **ex.experience_data,
        **c.contact_data,
        **pn.professional_note_data,
        **sd.stats_data,

         "metadata": {
            "apiVersion": "2.0.0",
            "lastUpdated": "2025-08-04T08:53:54.141Z",
            "dataCompleteness": "100%",
            "profileStatus": "Active",
            "verificationStatus": "Verified Student",
            "dataSource": "Official Profile Information",
            "updateFrequency": "Weekly",
            "nextUpdate": "2025-08-11T08:53:54.141Z",
            "endpoints": {
                "fullData": "/api/full_data",
                "ogImage": "/images/og-image",
                "profile": "/images/profile",
                "education": "/api/education",
                "skills": "/api/skills",
                "experience": "/api/experience",
                "contact": "/api/contact",
                "stats": "/api/stats"
            },
            "socialMedia": {
                "ogImage": "/images/og-image",
                "profileImage": "/images/suhail-profile.png",
                "shareableProfile": True
            }
    }}
