use crawlora_mcdonalds::{Client, McdonaldsCategoriesParams, ModelMcdonaldsCategoriesResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .mcdonalds
        .categories(McdonaldsCategoriesParams {
            ..Default::default()
        })
        .await?;
    let data: ModelMcdonaldsCategoriesResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
