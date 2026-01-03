from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

engine = create_async_engine(
    "mysql+aiomysql://user:password@localhost:3306/appdb",
    echo=False
)

AsyncSession = async_sessionmaker(engine, expire_on_commit=False)