# ─────────────────────────────────────────────────────
# AUTH ROUTES
# ─────────────────────────────────────────────────────

class LoginRequest(BaseModel):
    email: str
    password: str

@app.get('/auth/me')
def get_me(user = Depends(verify_token)):
    """Returns the current logged-in user's info from the token."""
    return {
        "uid": user["uid"],
        "email": user.get("email"),
        "name": user.get("name"),
    }

@app.post('/auth/verify')
def verify_token_route(user = Depends(verify_token)):
    """Frontend calls this after login to confirm the token works."""
    # Also fetch Firestore profile for role info
    doc = db.collection("users").document(user["uid"]).get()
    if not doc.exists:
        raise HTTPException(status_code=404, detail="User profile not found")
    profile = doc.to_dict()
    return {
        "uid": user["uid"],
        "email": user.get("email"),
        "role": profile.get("role"),
        "forcePasswordChange": profile.get("forcePasswordChange", False),
    }
