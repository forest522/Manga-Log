#  データベースのテーブルやカラムを定義するための機能を取り込む
from django.db import models

#  Django標準のユーザー情報や認証機能を継承し、独自のユーザーモデルを作成するために取り込む                
from django.contrib.auth.models import AbstractUser

#  メールアドレスを使った独自のユーザー作成処理を作るための土台を取り込む
from django.contrib.auth.models import BaseUserManager  

# BaseUserManagerを継承して、Manga Log独自のユーザー作成処理を定義する
class UserManager(BaseUserManager):
    # メールアドレス、パスワード、その他の情報を受け取って、ユーザーを作成するためのメソッドを定義する
    # extra_fieldsの先頭に**を付けることで、複数の項目をまとめて受け取れる辞書型になる    
    def create_user(self, email, password=None, **extra_fields):
        # メールアドレスが未入力の場合は、ユーザー作成処理を中止する  
        if not email:
            raise ValueError("メールアドレスは必須です。")  
        
        # パスワードが未入力の場合は、ユーザー作成処理を中止する
        if not password:
            raise ValueError("パスワードは必須です。")
        
        # get("name")で辞書からユーザー名を取得し、未入力か確認する　get()で辞書の中から、指定した項目の値を取り出したいときに使えるPython標準の機能
        # ユーザー名が未入力の場合は、ユーザー作成処理を中止する
        if not extra_fields.get("name"):
            raise ValueError("ユーザー名は必須です。")
        
        # メールアドレスのドメイン部分を小文字に統一する
        # 左側のemail:正規化後のメールアドレスを入れる変数、self:BaseUserManager から継承した機能を利用している
        # normalize:正規化、normalize_email():Djangoに備わっているメールアドレスの正規化機能（@以降を小文字にする）
        # 括弧内のemail:正規化する前のメールアドレス
        email = self.normalize_email(email)
        
        # メールアドレスとその他の項目をモデルに渡して、1人分のユーザー情報を作成する
        # 後続の処理でも使用できるように、作成したユーザー情報をuserに代入する
        user = self.model(email=email, **extra_fields)
        
        # パスワードを安全に管理するため、ハッシュ化してユーザー情報に設定する
        user.set_password(password)
        
        # 作成したユーザー情報をデータベースに保存する
        user.save(self=self._db)
        
        # 作成したユーザー情報を呼び出し元でも使用できるように返す
        return user
    
    # 管理者アカウントを作成するためのメソッド
    def create_superuser(self, email, password=None, **extra_fields):
        
        # 管理者権限が指定されていない場合はTrueを設定する
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        
        # 管理サイトへのアクセス権限がTrueでなければ、管理者の作成処理を中止する
        if extra_fields.get("is_staff")is not True:
            raise ValueError("管理者はis_staffはTrueである必要があります。")
        
        # すべての権限を持つ設定がTrueでなければ、管理者の作成処理を中止する
        if extra_fields.get("is_superuser")is not True:
            raise ValueError("管理者はis_superuserはTrueである必要があります。")
        
        # 共通するユーザー作成処理を再利用して、管理者アカウントを作成・保存する
        return self.create_user(email, password, **extra_fields)
          
#  AbstractUserを継承して、Manga Log独自のユーザーモデルを作成する
class User(AbstractUser):
    
    # メールアドレスの重複を禁止する（メールアドレスは一意である）                
    email = models.EmailField(unique=True)
    
    #  親クラスから継承したusernameを取り除く  
    username = None
    
    # ユーザー名を最大150文字で保存する（重複は許可する）                         
    name = models.CharField(max_length=150)
    
    # ER図に合わせてcreated_atを使用するため、親クラスのdate_joinedを取り除く  
    date_joined = None                      
    created_at = models.DateTimeField(auto_now_add=True)  # 作成日時を自動で記録する
    updated_at = models.DateTimeField(auto_now=True)      # 更新日時を自動で記録する
    
    USERNAME_FIELD = "email"     #  ユーザーを識別する項目をメールアドレスに変更する
    REQUIRED_FIELDS = ["name"]   #  管理者アカウントを作成する際に、メールアドレスとパスワードに加えて名前の入力も求める
    objects = UserManager()  # このUserモデルでは、Django標準のマネージャーではなく、自分で作成したUserManagerを使用する
    
    
