from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import logging

# ロガーの設定
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = FastAPI()

# Reactとの接続のためにCORSを許可
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React開発用URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Post(BaseModel):
    title: str
    body: str

posts = []

@app.get("/posts")
def get_posts():
    # print文の使用例
    print("GET /posts が呼び出されました")
    print(f"現在の投稿数: {len(posts)}")
    
    # ロガーの使用例（推奨）
    logger.info(f"投稿一覧を取得しました。投稿数: {len(posts)}")
    
    return posts

@app.post("/posts")
def create_post(post: Post):
    # print文の使用例
    print(f"新しい投稿が作成されました: {post.title}")
    
    # ロガーの使用例（推奨）
    logger.info(f"投稿を作成しました - タイトル: {post.title}, 本文: {post.body[:50]}...")
    
    posts.append(post)
    logger.debug(f"投稿リストに追加しました。現在の投稿数: {len(posts)}")
    
    return post