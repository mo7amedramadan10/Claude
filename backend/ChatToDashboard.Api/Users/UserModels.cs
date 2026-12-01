using System.Text.Json.Serialization;

namespace ChatToDashboard.Api.Users;

public static class UserRoles
{
    public const string Admin = "Admin";
    public const string User = "User";
}

public static class AuthMethods
{
    public const string Local = "Local";
    public const string ActiveDirectory = "ActiveDirectory";
}

/// <summary>
/// An account. Local accounts carry a password hash; Active Directory accounts carry
/// none — their credentials are verified against the configured directory on every
/// login instead. Per-source access (<see cref="AllowAllSystems"/>/<see cref="AllowedSystemsJson"/>
/// and the file equivalents) reuses the exact shape the chat request already sends as
/// <c>Sources.SourceSelection</c>, so it can be intersected with what the client asks for
/// without a separate model. Admins always have full access regardless of these flags.
/// Each repository file is its own independent source (<see cref="AllowAllFiles"/>/<see
/// cref="AllowedFilesJson"/>, a list of file ids) — at the same granularity as a system,
/// not grouped by category.
/// </summary>
public class AppUser
{
    public string Id { get; set; } = "";
    public string Username { get; set; } = "";
    public string DisplayName { get; set; } = "";
    public string PasswordHash { get; set; } = "";
    public string AuthMethod { get; set; } = AuthMethods.Local;
    public string Role { get; set; } = UserRoles.User;
    public bool IsActive { get; set; } = true;
    public bool AllowAllSystems { get; set; } = true;
    public string AllowedSystemsJson { get; set; } = "[]";
    public bool AllowAllFiles { get; set; } = true;
    public string AllowedFilesJson { get; set; } = "[]";
    public DateTime CreatedAt { get; set; }

    /// <summary>Which SaaS tenant (Organizations.Organization) this account belongs to —
    /// null only transiently, between a fresh row's INSERT and the startup backfill that
    /// assigns every pre-existing account to the default organization (see Program.cs).</summary>
    public string? OrganizationId { get; set; }

    /// <summary>Platform owner (us) — sees/manages every organization, not just their own.
    /// A separate flag rather than a third Role value so every existing [Authorize(Roles =
    /// UserRoles.Admin)] endpoint keeps working unchanged for an org admin who isn't one.</summary>
    public bool IsPlatformOwner { get; set; }

    /// <summary>الشاشات المسموحة لمستخدم عادي (JSON قائمة مفاتيح من <see cref="ScreenAccess.Screens"/>)؛ null = كل الشاشات. لا أثر له على المسؤول.</summary>
    public string? AllowedScreensJson { get; set; }
}

/// <summary>What the client sees — never the password hash.</summary>
public class UserInfo
{
    [JsonPropertyName("id")] public string Id { get; set; } = "";
    [JsonPropertyName("username")] public string Username { get; set; } = "";
    [JsonPropertyName("displayName")] public string DisplayName { get; set; } = "";
    [JsonPropertyName("authMethod")] public string AuthMethod { get; set; } = "";
    [JsonPropertyName("role")] public string Role { get; set; } = "";
    [JsonPropertyName("isActive")] public bool IsActive { get; set; }
    [JsonPropertyName("allowAllSystems")] public bool AllowAllSystems { get; set; }
    [JsonPropertyName("allowedSystems")] public List<string> AllowedSystems { get; set; } = new();
    [JsonPropertyName("allowAllFiles")] public bool AllowAllFiles { get; set; }
    [JsonPropertyName("allowedFiles")] public List<string> AllowedFiles { get; set; } = new();
    [JsonPropertyName("createdAt")] public DateTime CreatedAt { get; set; }
    [JsonPropertyName("organizationId")] public string? OrganizationId { get; set; }
    [JsonPropertyName("isPlatformOwner")] public bool IsPlatformOwner { get; set; }
    /// <summary>null = كل الشاشات.</summary>
    [JsonPropertyName("allowedScreens")] public List<string>? AllowedScreens { get; set; }
    /// <summary>جلسة «الدخول كمسؤول» من مالك المنصّة: اسمه (null في الجلسات العادية).</summary>
    [JsonPropertyName("impersonatedBy")] public string? ImpersonatedBy { get; set; }
    /// <summary>owner = مالك المنصّة داخل منظمة؛ admin = مسؤول المنظمة داخل حساب مستخدم.</summary>
    [JsonPropertyName("impersonationKind")] public string? ImpersonationKind { get; set; }
    /// <summary>اسم المنظمة في جلسة «الدخول كمسؤول» (لشريط العودة).</summary>
    [JsonPropertyName("organizationName")] public string? OrganizationName { get; set; }
}

public class LoginRequest
{
    [JsonPropertyName("username")] public string Username { get; set; } = "";
    [JsonPropertyName("password")] public string Password { get; set; } = "";

    /// <summary>The organization's slug, from its /o/{slug} link — required now that usernames
    /// are only unique within an organization, not system-wide (see
    /// AuthController.Login/UserStore.FindByUsernameInOrganizationAsync).</summary>
    [JsonPropertyName("orgSlug")] public string OrgSlug { get; set; } = "";
}

/// <summary>Body for both creating and updating a user (PUT leaves Password empty to keep it unchanged).</summary>
public class UserRequest
{
    [JsonPropertyName("username")] public string Username { get; set; } = "";
    [JsonPropertyName("displayName")] public string DisplayName { get; set; } = "";
    [JsonPropertyName("password")] public string? Password { get; set; }
    [JsonPropertyName("authMethod")] public string AuthMethod { get; set; } = AuthMethods.Local;
    [JsonPropertyName("role")] public string Role { get; set; } = UserRoles.User;
    [JsonPropertyName("isActive")] public bool IsActive { get; set; } = true;
    [JsonPropertyName("allowAllSystems")] public bool AllowAllSystems { get; set; } = true;
    [JsonPropertyName("allowedSystems")] public List<string> AllowedSystems { get; set; } = new();
    [JsonPropertyName("allowAllFiles")] public bool AllowAllFiles { get; set; } = true;
    [JsonPropertyName("allowedFiles")] public List<string> AllowedFiles { get; set; } = new();
    /// <summary>الشاشات المسموحة؛ null = كل الشاشات (يُتجاهل للمسؤول).</summary>
    [JsonPropertyName("allowedScreens")] public List<string>? AllowedScreens { get; set; }
}
