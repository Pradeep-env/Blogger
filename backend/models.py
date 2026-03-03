import uuid
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.dialects.postgresql import UUID, JSONB
from werkzeug.security import generate_password_hash, check_password_hash
db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = db.Column(db.String(60), nullable=False)
    email = db.Column(db.String(60), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    profile = db.relationship('Profile', backref='user', uselist=False, cascade="all, delete-orphan")
    drafts = db.relationship('Draft', backref='author', lazy=True)

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)

class Profile(db.Model):
    __tablename__ = 'profile'
    user_id = db.Column(UUID(as_uuid=True), db.ForeignKey('users.id', ondelete='CASCADE'), primary_key=True)
    dob = db.Column(db.Date)
    gender = db.Column(db.String(10))
    topics = db.Column(JSONB)
    slack_webhook_url = db.Column(db.Text)

    ai_api = db.Column(db.Text)
    google_search_api = db.Column(db.Text)
    hashnode_api = db.Column(db.Text)
    substack_api = db.Column(db.Text)

class Trend(db.Model):
    __tablename__ = 'trends'
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = db.Column(db.String(100), nullable=False)
    search_volume = db.Column(db.Integer)
    growth_per = db.Column(db.Integer)
    source_metadata = db.Column(JSONB)
    discovered_at = db.Column(db.DateTime, default=datetime.utcnow)

class Draft(db.Model):
    __tablename__ = 'drafts'
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = db.Column(UUID(as_uuid=True), db.ForeignKey('users.id', ondelete='CASCADE'))
    trend_id = db.Column(UUID(as_uuid=True), db.ForeignKey('trends.id'))
    title = db.Column(db.Text)
    content_json = db.Column(JSONB)
    status = db.Column(db.String(20), default='draft')
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class PublishLog(db.Model):
    __tablename__ = 'publish_logs'
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = db.Column(UUID(as_uuid=True), db.ForeignKey('users.id'))
    draft_id = db.Column(UUID(as_uuid=True), db.ForeignKey('drafts.id'))
    platform = db.Column(db.String(20))
    status = db.Column(db.String(20), default='pending')
    external_url = db.Column(db.Text)
    published_at = db.Column(db.DateTime, default=datetime.utcnow)
