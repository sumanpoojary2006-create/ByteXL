## The brief from the coding club

The college's coding club, CodeCraft, wants a small website with two pages: a home page that tells visitors what the club does and when the next meetup is, and an about page that introduces the club's coordinators. Visitors must be able to move between the two pages from a navigation bar on each page, and the bar must show which page they are on.

![Both pages share a navigation bar that links them using url names](images/u11-03-two-page-site-map.png)

> Both pages share a navigation bar that links them using url names

The club's details will change every semester, so they must live in the views as data, not be typed into the HTML. You will build the site as a Django project with one app, two views and two templates. Plan for about three hours.

The club name, people and details are invented for the exercise.

## Part 1: Set-up

Create a project folder `codecraft-site` with a virtual environment, Django installed and recorded in `requirements.txt`, a project named `codecraft` created in the current folder, and an app named `club` registered in `INSTALLED_APPS`. Set `TIME_ZONE = "Asia/Kolkata"` and run the migrations.

## Part 2: URLs

The app's `club/urls.py` defines both pages, and `codecraft/urls.py` includes it at the site root.

| Path | View | URL name |
|---|---|---|
| `/` | `home` | `home` |
| `/about/` | `about` | `about` |

## Part 3: The home page

The `home` view renders `club/home.html` with this context:

| Key | Value |
|---|---|
| `page` | `"home"` |
| `club` | `"CodeCraft"` |
| `tagline` | `"Weekly problem solving for every year and branch"` |
| `next_meetup` | A dictionary with `topic` `"Sliding Window Problems"`, `venue` `"Lab 204, Block C"` and `when` set to `datetime(2026, 12, 5, 16, 0)` made time-zone aware for Asia/Kolkata |
| `activities` | The list `["Weekly contests", "Peer code reviews", "Mock interviews", "Hackathon teams"]` |

The template must show the club name in an `<h1>`, the tagline, a "Next meetup" section with the topic, the venue and the date and time formatted like `Saturday 5 December, 4:00 PM`, and the activities as a bulleted list produced by a `{% for %}` loop.

## Part 4: The about page

The `about` view renders `club/about.html` with:

| Key | Value |
|---|---|
| `page` | `"about"` |
| `club` | `"CodeCraft"` |
| `founded` | `2021` |
| `coordinators` | A list of four dictionaries, each with `name`, `year` and `role` |

Use these coordinators, in this order:

| Name | Year | Role |
|---|---|---|
| Ananya Reddy | 4 | President |
| Rahul Varma | 3 | Contest lead |
| Fatima Begum | 3 | Mentorship lead |
| Karthik Rao | 2 | Events |

The template shows an `<h1>` reading `About CodeCraft`, a sentence giving the founding year, and the coordinators in an HTML `<table>` with a header row (Name, Year, Role). The Year column must show `4th year`, `3rd year`, `2nd year` and so on; produce the suffix in the template with `{% if %}` and `{% elif %}` on the year, not by storing strings like `"3rd"` in the view. Below the table, show `N coordinators` using the `length` filter on the list.

## Part 5: The navigation bar

Both templates start their `<body>` with the same navigation bar:

- A link to the home page with the text `Home` and a link to the about page with the text `About`.
- Both `href` values produced with the `{% url %}` tag by URL name. No hand-written paths.
- The link for the current page carries `class="active"`, decided in the template by comparing the `page` context variable; the other link has no class attribute.

Add a small `<style>` block in each template's `<head>` that makes `.active` links bold. No other styling is required.

## Checkpoints

With the development server running:

| Request | Expected |
|---|---|
| `/` | Status 200; `Next meetup` section shows `Saturday 5 December, 4:00 PM`; 4 activities listed; the `Home` link has `class="active"` |
| `/about/` | Status 200; table with a header row and 4 coordinator rows; `4th year`, `3rd year`, `3rd year`, `2nd year`; text `4 coordinators`; the `About` link has `class="active"` |
| `/about` (no slash) | Redirects to `/about/` |
| `/contact/` | Status 404 |

## Reference solution

<!-- onecompiler-django: m03 -->
Try the project yourself first. If you get stuck, or want to check your work, this is a complete working solution. Press **Run**, use the site in the preview, and open the files on the left to read the code. Everything runs in the browser and the project prepares its own database.

<iframe frameBorder="0" height="620" src="https://onecompiler.com/embed/django/45am3kn76" title="Django project m03" allow="clipboard-read; clipboard-write" width="100%"></iframe>
<!-- /onecompiler-django: m03 -->

## Where to Build This Project

Build this project in a ByteXL Nimbus workspace, a ready-made coding environment that opens in your browser, so nothing needs to be installed on your computer.

1. Go to [bytexl.app/nimbus](https://bytexl.app/nimbus).
2. Click **Create new workspace**.

![The Nimbus dashboard with the Create new workspace button highlighted](https://s3.ap-south-1.amazonaws.com/static.bytexl.app/uploads/44sjn9mdv/content/nimbus-python/01_create_new_workspace.png)

3. In the template window, type **Django** in the search box, click the **Django** card, then click **Next**.

![Search for Django, select the Django card and click Next](images/nimbus-django-pick-template.png)

4. Enter a workspace name, for example `home-and-about`, and click **Launch Workspace**.

![Enter a workspace name and launch the Django workspace](images/nimbus-django-launch.png)

5. Wait for the workspace to open. The editor is on the left and the terminal is at the bottom. Run the project commands from the terminal and edit your files in the editor.
