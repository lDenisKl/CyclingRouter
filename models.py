from sqlalchemy import Column, Integer, String, Text, JSON, ForeignKey
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()


class RouteGroup(Base):
    __tablename__ = 'route_groups'
    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    info_text = Column(JSON)
    img = Column(String(255))
    edited = Column(Integer, default=0)
    routes_id = Column(JSON)
    routes = relationship('Route', back_populates='group')


class Route(Base):
    __tablename__ = 'routes'
    id = Column(Integer, primary_key=True)
    group_id = Column(Integer, ForeignKey('route_groups.id'))
    title = Column(String(255), nullable=False)
    description = Column(Text)
    info_text = Column(JSON)
    img = Column(String(255))
    text = Column(Text)
    coverage = Column(String(255))
    length = Column(String(50))
    level = Column(Integer)
    age = Column(String(20))
    map_embed = Column(Text)
    group = relationship('RouteGroup', back_populates='routes')
    content_steps = relationship(
        'RouteContent', back_populates='route',
        order_by='RouteContent.step_order',
        lazy='joined',
    )


class RouteContent(Base):
    __tablename__ = 'route_content'
    id = Column(Integer, primary_key=True, autoincrement=True)
    route_id = Column(Integer, ForeignKey('routes.id'))
    step_order = Column(Integer, nullable=False)
    img_file_name = Column(String(255))
    caption = Column(Text)
    alt = Column(String(255))
    route = relationship('Route', back_populates='content_steps')


class Level(Base):
    __tablename__ = 'levels'
    id = Column(Integer, primary_key=True)
    name = Column(String(10), nullable=False)
    description = Column(Text)


class InfoBlock(Base):
    __tablename__ = 'info_blocks'
    key = Column(String(50), primary_key=True)
    title = Column(String(255))
    info_text = Column(JSON)
