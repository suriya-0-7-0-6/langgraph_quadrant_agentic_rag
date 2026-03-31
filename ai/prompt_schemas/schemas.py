from pydantic import BaseModel, Field
from typing import Literal

class Query_Rewriter_Schema(BaseModel):
    rewritten_query: str = Field(..., description="Rewritten user query")

class Topic_Validator_Schema(BaseModel):
    on_topic: bool = Field(..., description="Whether the query is on topic based on the domain description.")

class Subquery_Generator_Schema(BaseModel):
    subqueries: list[str] = Field(..., description="List of subqueries")

class Metadata_Generator_Schema(BaseModel):
    year: int | None = Field(..., description="Year of the document")
    topic: Literal["API", "Integration", "Configuration", "Best Practices", "Other"] = Field(..., description="Topic of the document")

metadata_schema = Metadata_Generator_Schema.model_json_schema()