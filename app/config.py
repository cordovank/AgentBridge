from pydantic import BaseSettings, Field


class Settings(BaseSettings):
    # Service
    service_name: str = "AgentBridge"
    environment: str = "local"

    # CRM integration
    crm_base_url: str = Field(..., env="CRM_BASE_URL")
    crm_api_token: str = Field(..., env="CRM_API_TOKEN")

    # LLM
    llm_provider: str = Field("openai", env="LLM_PROVIDER")
    llm_model: str = Field("gpt-5-nano", env="LLM_MODEL")
    llm_api_key: str | None = Field(default=None, env="OPENAI_API_KEY")

    # UI
    enable_ui: bool = Field(default=True, env="ENABLE_UI")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        # extra = "ignore"


settings = Settings()
