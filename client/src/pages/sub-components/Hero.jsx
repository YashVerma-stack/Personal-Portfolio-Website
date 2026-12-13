
import axios from "axios";
import React, { useEffect, useState } from "react";
import { Typewriter } from "react-simple-typewriter";
import { FaGithub, FaLinkedin } from "react-icons/fa";
import { ExternalLink } from "lucide-react";
import { Button } from "@/components/ui/button";

const Hero = () => {
  const [user, setUser] = useState({});

  useEffect(() => {
    const getMyProfile = async () => {
      try {
        const { data } = await axios.get(
          "http://localhost:4000/api/v1/user/me/portfolio",
          { withCredentials: true }
        );

        setUser(data.user);
      } catch (error) {
        console.error("Failed to fetch profile:", error);
      }
    };

    getMyProfile();
  }, []);

  return (
    <div className="w-full text-foreground transition-colors duration-300">

      {/* Availability */}
      <div className="mb-3 flex items-center gap-2">
        <span className="h-2.5 w-2.5 rounded-full bg-green-500" />
        <p className="text-sm font-medium text-muted-foreground">
          Online
        </p>
      </div>

      {/* Introduction */}
      <h1 className="mb-4 overflow-hidden text-2xl font-semibold tracking-wide sm:text-3xl md:text-5xl">
        Hi, I'm {user.fullName || "Developer"}.
      </h1>

      {/* Animated Designations */}
      <h2 className="overflow-hidden text-xl font-bold tracking-widest sm:text-2xl md:text-4xl">
        <Typewriter
          words={[
            "PYTHON DEVELOPER",
            "MERN STACK DEVELOPER",
            "AI ENGINEER",
            "FASTAPI DEVELOPER",
          ]}
          loop={50}
          cursor
          typeSpeed={70}
          deleteSpeed={50}
          delaySpeed={100}
        />
      </h2>

      {/* Social Links */}
      <div className="mt-6 flex w-fit items-center gap-5 rounded-2xl border border-border bg-card px-5 py-3 shadow-sm transition-colors duration-300">

        <a
          href={user.gitHubURL || "https://github.com/YashVerma-stack"}
          target="_blank"
          rel="noopener noreferrer"
          aria-label="GitHub profile"
        >
          <FaGithub className="h-7 w-7 text-foreground transition-transform hover:scale-110" />
        </a>

        <a
          href={user.linkedInURL || "https://www.linkedin.com/in/yash1verma/"}
          target="_blank"
          rel="noopener noreferrer"
          aria-label="LinkedIn profile"
        >
          <FaLinkedin className="h-7 w-7 text-sky-600 transition-transform hover:scale-110 dark:text-sky-400" />
        </a>
      </div>

      {/* Action Buttons */}
      <div className="mt-6 flex flex-wrap gap-3 md:mt-8">

        <a
          href={user.gitHubURL || "https://github.com/YashVerma-stack"}
          target="_blank"
          rel="noopener noreferrer"
        >
          <Button
            variant="default"
            className="flex items-center gap-2 rounded-full"
          >
            <FaGithub size={18} />
            GitHub
          </Button>
        </a>

        {user.resume?.url && (
          <a
            href={user.resume.url}
            target="_blank"
            rel="noopener noreferrer"
          >
            <Button
              variant="outline"
              className="flex items-center gap-2 rounded-full"
            >
              <ExternalLink size={18} />
              Resume
            </Button>
          </a>
        )}
      </div>

      {/* About Me */}
      <p className="mt-8 max-w-3xl text-base leading-8 tracking-wide text-muted-foreground sm:text-lg">
        {user.aboutMe}
      </p>

      <hr className="my-8 border-border md:my-10" />
    </div>
  );
};

export default Hero;
