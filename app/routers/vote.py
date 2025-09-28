from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy.orm import Session
from ..schemas import Vote
from ..oauth2 import get_current_user
from ..database import get_db
from ..models import Vote as VoteModel, Post as PostModel

router = APIRouter(prefix="/vote", tags=["Vote"])


@router.post("/", status_code=status.HTTP_201_CREATED)
def vote(
    vote_data: Vote,
    db: Session = Depends(get_db),
    current_user: int = Depends(get_current_user),
):
    post_data = db.query(VoteModel).filter(PostModel.id == vote_data.post_id).first()
    if not post_data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Post doesnot exist"
        )
    vote_query = db.query(VoteModel).filter(
        VoteModel.post_id == vote_data.post_id, VoteModel.user_id == current_user.id
    )
    vote_found = vote_query.first()
    if vote_data.dir == 1:
        if vote_found:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User already voted this post",
            )
        new_vote = VoteModel(post_id=vote_data.post_id, user_id=current_user.id)
        db.add(new_vote)
        db.commit()
        return {"message": "Voted successfully"}
    elif vote_data.dir == 0:
        if not vote_found:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Vote does not exits"
            )
        vote_query.delete(synchronize_session=False)
        db.commit()
        return {"message": "Removed the vote successfully"}
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid data"
        )
