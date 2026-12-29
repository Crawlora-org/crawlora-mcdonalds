require_relative "lib/crawlora/mcdonalds/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-mcdonalds"
  spec.version = Crawlora::Mcdonalds::VERSION
  spec.summary = "McDonald's API client for Crawlora (6 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted McDonald's API. Access restaurant locations, national and restaurant menus, menu categories, and nutrition details. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-mcdonalds", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-mcdonalds/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
